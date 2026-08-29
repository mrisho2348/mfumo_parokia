# Generated manually for community-leader collection workflows.
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ('wanajumuiya', '0003_community_leader_member_user'),
        ('fedha', '0004_alter_contribution_contribution_type_baptismlevyrate'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='CollectionBatch',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('status', models.CharField(choices=[('DRAFT', 'Rasimu'), ('SUBMITTED', 'Yamewasilishwa'), ('APPROVED', 'Yameidhinishwa'), ('REJECTED', 'Yamekataliwa')], default='DRAFT', max_length=12)),
                ('submitted_at', models.DateTimeField(blank=True, null=True)), ('approved_at', models.DateTimeField(blank=True, null=True)),
                ('notes', models.TextField(blank=True)), ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)),
                ('approved_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='approved_collection_batches', to=settings.AUTH_USER_MODEL)),
                ('community', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='collection_batches', to='wanajumuiya.community')),
                ('created_by', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='created_collection_batches', to=settings.AUTH_USER_MODEL)),
            ], options={'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='HouseholdPledge',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('pledge_type', models.CharField(choices=[('MAVUNO', 'Mavuno'), ('MAENDELEO', 'Maendeleo')], default='MAVUNO', max_length=12)),
                ('pledged_amount', models.DecimalField(decimal_places=2, max_digits=12)), ('notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)), ('updated_at', models.DateTimeField(auto_now=True)),
                ('created_by', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='created_pledges', to=settings.AUTH_USER_MODEL)),
                ('financial_year', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='household_pledges', to='fedha.financialyear')),
                ('household', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='pledges', to='wanajumuiya.household')),
            ], options={'ordering': ['household__head_of_household'], 'unique_together': {('household', 'financial_year', 'pledge_type')}},
        ),
        migrations.AddField(model_name='contribution', name='collection_batch', field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='contributions', to='fedha.collectionbatch', verbose_name='Kifurushi cha Makusanyo')),
    ]
