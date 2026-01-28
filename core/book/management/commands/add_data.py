import pandas as pd
from django.core.management.base import BaseCommand
from book.models import Book
from sqlalchemy import create_engine
from django.conf import settings

class Command(BaseCommand):
    help = "A Command to add data from an Excel file to the database"

    def handle(self, *args, **options):
        excel_file = 'books.ods'
        df = pd.read_excel(excel_file)
        
        # Get settings from your project's settings.py
        db_settings = settings.DATABASES['default']
        
        # Build the URL using 'pgdb' (the service name in docker-compose.yml)
        database_url = 'postgresql://{user}:{password}@pgdb:5432/{database}'.format(
            user=db_settings['USER'],
            password=db_settings['PASSWORD'],
            database=db_settings['NAME']
        )
        
        # Pass the URL into the engine
        engine = create_engine(database_url)

        self.stdout.write("Connecting to Docker database at 'pgdb'...")
        
        # Use append to avoid breaking Django's table structure
        df.to_sql(Book._meta.db_table, if_exists='append', con=engine, index=False)
        
        self.stdout.write(self.style.SUCCESS('Successfully imported data!'))