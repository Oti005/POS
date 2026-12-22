from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.permissions import IsOwnerOrManagerReadOnly

from .models import BusinessProfile


class BusinessSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessProfile
        fields = ["name", "phone", "email", "address", "kra_pin",
                  "currency", "timezone"]
        read_only_fields = ["currency", "timezone"]


class BusinessView(APIView):
    permission_classes = [IsOwnerOrManagerReadOnly]

    def get(self, request):
        profile = BusinessProfile.objects.first()
        if profile is None:
            return Response({"detail": "Not set up yet."}, status=404)
        return Response(BusinessSerializer(profile).data)

    def put(self, request):   # create it, or update it
        profile = BusinessProfile.objects.first()
        form = BusinessSerializer(profile, data=request.data)
        form.is_valid(raise_exception=True)
        form.save()
        return Response(form.data, status=200 if profile else 201)