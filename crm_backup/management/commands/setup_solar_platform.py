"""
Django management command to setup initial data for Solar Platform
Usage: python manage.py setup_solar_platform
"""

from django.core.management.base import BaseCommand
from crm.solar_models import (
    State, PrimaryRole, SecondaryCapability, ProductType,
    ServiceOffered, Certification, ComplianceDeclaration
)


class Command(BaseCommand):
    help = 'Setup initial data for Solar Platform'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Setting up Solar Platform...'))
        
        # 1. Create States
        self.stdout.write('Creating Indian States...')
        states_data = [
            'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar',
            'Chhattisgarh', 'Goa', 'Gujarat', 'Haryana',
            'Himachal Pradesh', 'Jharkhand', 'Karnataka', 'Kerala',
            'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya',
            'Mizoram', 'Nagaland', 'Odisha', 'Punjab',
            'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana',
            'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal',
            'Delhi', 'Andaman and Nicobar Islands', 'Chandigarh',
            'Dadra and Nagar Haveli and Daman and Diu', 'Jammu and Kashmir',
            'Ladakh', 'Lakshadweep', 'Puducherry'
        ]
        
        for state_name in states_data:
            State.objects.get_or_create(name=state_name)
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(states_data)} states'))
        
        # 2. Create Primary Roles
        self.stdout.write('Creating Primary Roles...')
        roles_data = [
            ('OEM / Manufacturer', 'oem'),
            ('Authorized Distributor', 'distributor'),
            ('EPC / Installer', 'epc'),
            ('Service Provider (O&M / AMC)', 'service'),
            ('Consultant', 'consultant'),
            ('Financier', 'financier'),
            ('Insurance Partner', 'insurance'),
        ]
        
        for name, code in roles_data:
            PrimaryRole.objects.get_or_create(name=name, defaults={'code': code})
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(roles_data)} primary roles'))
        
        # 3. Create Secondary Capabilities
        self.stdout.write('Creating Secondary Capabilities...')
        capabilities_data = [
            ('Residential (≤10 kW)', 'residential'),
            ('Commercial (10–100 kW)', 'commercial'),
            ('Industrial (100 kW+)', 'industrial'),
            ('Ground-mounted', 'ground'),
            ('Rooftop', 'rooftop'),
        ]
        
        for name, code in capabilities_data:
            SecondaryCapability.objects.get_or_create(name=name, defaults={'code': code})
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(capabilities_data)} capabilities'))
        
        # 4. Create Product Types
        self.stdout.write('Creating Product Types...')
        products_data = [
            ('Solar Panels', 'panels'),
            ('Inverters', 'inverters'),
            ('Batteries', 'batteries'),
            ('Mounting Structures', 'mounting'),
            ('Complete Systems', 'complete'),
            ('EV Chargers', 'ev_chargers'),
            ('BOS Components', 'bos'),
        ]
        
        for name, code in products_data:
            ProductType.objects.get_or_create(name=name, defaults={'code': code})
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(products_data)} product types'))
        
        # 5. Create Services
        self.stdout.write('Creating Services Offered...')
        services_data = [
            ('Installation', 'installation'),
            ('AMC / O&M', 'amc'),
            ('Net Metering Support', 'net_metering'),
            ('DISCOM Approvals', 'discom'),
            ('Structural Audit', 'structural'),
            ('Monitoring', 'monitoring'),
        ]
        
        for name, code in services_data:
            ServiceOffered.objects.get_or_create(name=name, defaults={'code': code})
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(services_data)} services'))
        
        # 6. Create Certifications
        self.stdout.write('Creating Certifications...')
        certifications_data = [
            'ISO 9001:2015 (Quality Management)',
            'ISO 14001:2015 (Environmental Management)',
            'ISO 45001:2018 (Occupational Health & Safety)',
            'IEC 61215 (PV Module Testing)',
            'IEC 61730 (PV Module Safety)',
            'Bureau of Indian Standards (BIS)',
            'MNRE Approved',
        ]
        
        for cert_name in certifications_data:
            Certification.objects.get_or_create(name=cert_name)
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(certifications_data)} certifications'))
        
        # 7. Create Compliance Declarations
        self.stdout.write('Creating Compliance Declarations...')
        declarations_data = [
            ('I declare GST compliance for all transactions on this platform', True, 1),
            ('I confirm all products listed are authentic and properly certified', True, 2),
            ('I comply with all installation safety standards and regulations', True, 3),
            ('I consent to data sharing as per platform privacy policy', True, 4),
            ('I accept the Terms of Service and Vendor Guidelines', True, 5),
        ]
        
        for declaration_text, is_required, order in declarations_data:
            ComplianceDeclaration.objects.get_or_create(
                declaration_text=declaration_text,
                defaults={'is_required': is_required, 'order': order}
            )
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(declarations_data)} compliance declarations'))
        
        self.stdout.write(self.style.SUCCESS('\n✓ Solar Platform setup completed successfully!'))
        self.stdout.write(self.style.WARNING('\nNext steps:'))
        self.stdout.write('1. Run: python manage.py migrate')
        self.stdout.write('2. Access admin panel to start adding vendors and users')
        self.stdout.write('3. Create forms for vendor registration')

