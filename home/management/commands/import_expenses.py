from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from home.models import BookDistribution
import pandas as pd
import os
from datetime import datetime
import random

class Command(BaseCommand):
    help = 'Import expense data from Excel file'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            default='Books Distribution Expenses.xlsx',
            help='Path to the Excel file'
        )

    def handle(self, *args, **options):
        excel_file = options['file']
        
        if not os.path.exists(excel_file):
            self.stdout.write(
                self.style.ERROR(f'Excel file "{excel_file}" not found!')
            )
            return

        try:
            # Read the Excel file
            df = pd.read_excel(excel_file)
            self.stdout.write(f'Found {len(df)} records in Excel file')

            # Get or create a user (use the superuser we created)
            user = User.objects.filter(is_superuser=True).first()
            if not user:
                self.stdout.write(
                    self.style.ERROR('No superuser found! Please create a superuser first.')
                )
                return
            
            self.stdout.write(f'Using user: {user.username} for imported records')

            # Category mapping from book categories to expense categories
            category_mapping = {
                'Technology': 'Other',
                'Science': 'Other', 
                'Business': 'Other',
                'Education': 'Other',
                'Fiction': 'Entertainment',
                'Non-Fiction': 'Entertainment',
                'Health': 'Necessities',
                'Travel': 'Travel',
                'Food': 'Food',
                'Shopping': 'Shopping'
            }

            # Clear existing data (optional)
            if self.confirm_action("Do you want to clear existing expense data?"):
                BookDistribution.objects.all().delete()
                self.stdout.write('Cleared existing expense data')

            created_count = 0
            error_count = 0

            for index, row in df.iterrows():
                try:
                    # Parse the expense amount
                    expense_amount = float(row['distribution_expense'])
                    
                    # Convert to integer (multiply by 100 to handle cents if needed)
                    expense_amount_int = int(expense_amount * 100)  # Convert to cents
                    
                    # Map category
                    book_category = str(row['category']) if pd.notna(row['category']) else 'Other'
                    expense_category = category_mapping.get(book_category, 'Other')
                    
                    # Parse date
                    try:
                        if pd.notna(row['published_date']):
                            # Try to parse the date
                            date_str = str(row['published_date'])
                            if len(date_str) == 4:  # Just a year
                                expense_date = datetime(int(date_str), random.randint(1, 12), random.randint(1, 28)).date()
                            else:
                                expense_date = pd.to_datetime(row['published_date']).date()
                        else:
                            expense_date = datetime.now().date()
                    except:
                        expense_date = datetime.now().date()

                    # Create the expense record with book information
                    BookDistribution.objects.create(
                        user=user,
                        add_money='Expense',
                        quantity=expense_amount_int,
                        Date=expense_date,
                        Category=expense_category,
                        book_title=str(row['title'])[:500] if pd.notna(row['title']) else '',
                        book_authors=str(row['authors'])[:300] if pd.notna(row['authors']) else '',
                        book_publisher=str(row['publisher'])[:200] if pd.notna(row['publisher']) else '',
                        book_category=str(row['category'])[:100] if pd.notna(row['category']) else '',
                        book_id=str(row['id'])[:50] if pd.notna(row['id']) else ''
                    )
                    created_count += 1

                    if created_count % 100 == 0:
                        self.stdout.write(f'Imported {created_count} records...')

                except Exception as e:
                    error_count += 1
                    if error_count <= 5:  # Show first 5 errors
                        self.stdout.write(
                            self.style.WARNING(f'Error processing row {index}: {str(e)}')
                        )

            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully imported {created_count} expense records!'
                )
            )
            
            if error_count > 0:
                self.stdout.write(
                    self.style.WARNING(f'Encountered {error_count} errors during import')
                )

        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Failed to read Excel file: {str(e)}')
            )

    def confirm_action(self, message):
        """Ask user for confirmation"""
        response = input(f'{message} (y/N): ')
        return response.lower() in ['y', 'yes']