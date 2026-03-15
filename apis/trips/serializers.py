from rest_framework import serializers
from trips.models import Project, ProjectPlace
from .services import validate_artic_place, find_artwork_id_by_query


class ProjectPlaceSerializer(serializers.ModelSerializer):
    external_id = serializers.IntegerField(required=False)

    class Meta:
        model = ProjectPlace
        fields = ['id', 'external_id', 'notes', 'is_visited']

    def validate(self, data):
        external_id = data.get('external_id')
        notes = data.get('notes', '')

        if not external_id:
            if not notes:
                raise serializers.ValidationError(
                    "Need either external_id or text in notes to search."
                )

            found_id = find_artwork_id_by_query(notes)
            if not found_id:
                raise serializers.ValidationError(
                    f"Unable to find the work you requested: '{notes}'"
                )

            data['external_id'] = found_id

        validate_artic_place(data['external_id'])

        return data


class ProjectSerializer(serializers.ModelSerializer):
    places = ProjectPlaceSerializer(many=True, required=False)

    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'start_date',
                  'is_completed', 'places']
        read_only_fields = ['is_completed']

    def validate_places(self, value):
        if len(value) > 10:
            raise serializers.ValidationError(
                "A project cannot have more than 10 places."
            )

        external_ids = [item['external_id']
                        for item in value if 'external_id' in item]
        if len(external_ids) != len(set(external_ids)):
            raise serializers.ValidationError(
                "You cannot add the same location to a project twice."
            )
        return value

    def create(self, validated_data):
        places_data = validated_data.pop('places', [])
        project = Project.objects.create(**validated_data)

        for place_data in places_data:
            ProjectPlace.objects.create(project=project, **place_data)

        project.update_status()
        return project
