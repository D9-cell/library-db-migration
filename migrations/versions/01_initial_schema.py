"""initial_schema

Revision ID: 01_initial_schema
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision = '01_initial_schema'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # --- 1. Independent Tables ---
    
    # users
    op.create_table('users',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('username', sa.String(length=50), nullable=False),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=True),
        sa.Column('full_name', sa.String(length=100), nullable=True),
        sa.Column('phone', sa.String(length=20), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=False),
        sa.Column('is_deleted', sa.Boolean(), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(), nullable=True),
        sa.Column('last_login_at', sa.TIMESTAMP(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
        sa.UniqueConstraint('username')
    )
    
    # roles
    op.create_table('roles',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('name', sa.String(length=50), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )
    
    # permissions
    op.create_table('permissions',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('code', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('code')
    )
    
    # library_branches
    op.create_table('library_branches',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('name', sa.String(length=100), nullable=True),
        sa.Column('address', sa.Text(), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    
    # system_configs
    op.create_table('system_configs',
        sa.Column('key', sa.String(length=100), nullable=False),
        sa.Column('value', sa.String(length=255), nullable=True),
        sa.PrimaryKeyConstraint('key')
    )

    # books
    op.create_table('books',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('isbn', sa.String(length=20), nullable=True),
        sa.Column('title', sa.String(length=255), nullable=True),
        sa.Column('publisher', sa.String(length=100), nullable=True),
        sa.Column('edition', sa.String(length=50), nullable=True),
        sa.Column('category', sa.String(length=100), nullable=True),
        sa.Column('language', sa.String(length=50), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )

    # --- 2. Dependent Tables (Level 1) ---
    
    # user_roles
    op.create_table('user_roles',
        sa.Column('user_id', sa.BigInteger(), nullable=False),
        sa.Column('role_id', sa.BigInteger(), nullable=False),
        sa.ForeignKeyConstraint(['role_id'], ['roles.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('user_id', 'role_id')
    )
    
    # role_permissions
    op.create_table('role_permissions',
        sa.Column('role_id', sa.BigInteger(), nullable=False),
        sa.Column('permission_id', sa.BigInteger(), nullable=False),
        sa.ForeignKeyConstraint(['permission_id'], ['permissions.id'], ),
        sa.ForeignKeyConstraint(['role_id'], ['roles.id'], ),
        sa.PrimaryKeyConstraint('role_id', 'permission_id')
    )
    
    # sections
    op.create_table('sections',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('branch_id', sa.BigInteger(), nullable=True),
        sa.Column('name', sa.String(length=100), nullable=True),
        sa.ForeignKeyConstraint(['branch_id'], ['library_branches.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    
    # book_authors
    op.create_table('book_authors',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('book_id', sa.BigInteger(), nullable=True),
        sa.Column('author_name', sa.String(length=100), nullable=True),
        sa.ForeignKeyConstraint(['book_id'], ['books.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # audit_logs
    op.create_table('audit_logs',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('actor_id', sa.BigInteger(), nullable=True),
        sa.Column('action', sa.String(length=100), nullable=True),
        sa.Column('entity_type', sa.String(length=50), nullable=True),
        sa.Column('entity_id', sa.BigInteger(), nullable=True),
        sa.Column('old_value', sa.JSON(), nullable=True),
        sa.Column('new_value', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.ForeignKeyConstraint(['actor_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # notifications
    op.create_table('notifications',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('user_id', sa.BigInteger(), nullable=True),
        sa.Column('type', sa.String(length=20), nullable=True),
        sa.Column('message', sa.Text(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # reservations
    op.create_table('reservations',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('user_id', sa.BigInteger(), nullable=True),
        sa.Column('book_id', sa.BigInteger(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.ForeignKeyConstraint(['book_id'], ['books.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # --- 3. Dependent Tables (Level 2) ---

    # racks
    op.create_table('racks',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('section_id', sa.BigInteger(), nullable=True),
        sa.Column('code', sa.String(length=50), nullable=True),
        sa.ForeignKeyConstraint(['section_id'], ['sections.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    
    # --- 4. Dependent Tables (Level 3) ---

    # book_copies
    op.create_table('book_copies',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('book_id', sa.BigInteger(), nullable=True),
        sa.Column('barcode', sa.String(length=100), nullable=True),
        sa.Column('rack_id', sa.BigInteger(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.ForeignKeyConstraint(['book_id'], ['books.id'], ),
        sa.ForeignKeyConstraint(['rack_id'], ['racks.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('barcode')
    )
    op.create_index('idx_book_copy_status', 'book_copies', ['book_id', 'status'])

    # --- 5. Dependent Tables (Level 4) ---

    # borrow_transactions
    op.create_table('borrow_transactions',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('user_id', sa.BigInteger(), nullable=True),
        sa.Column('book_copy_id', sa.BigInteger(), nullable=True),
        sa.Column('issued_at', sa.TIMESTAMP(), nullable=True),
        sa.Column('due_date', sa.TIMESTAMP(), nullable=True),
        sa.Column('returned_at', sa.TIMESTAMP(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.Column('issued_by', sa.BigInteger(), nullable=True),
        sa.Column('received_by', sa.BigInteger(), nullable=True),
        sa.ForeignKeyConstraint(['book_copy_id'], ['book_copies.id'], ),
        sa.ForeignKeyConstraint(['issued_by'], ['users.id'], ),
        sa.ForeignKeyConstraint(['received_by'], ['users.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_borrow_tx_user_status', 'borrow_transactions', ['user_id', 'status'])

    # --- 6. Dependent Tables (Level 5) ---

    # fines
    op.create_table('fines',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('borrow_transaction_id', sa.BigInteger(), nullable=True),
        sa.Column('user_id', sa.BigInteger(), nullable=True),
        sa.Column('amount', sa.DECIMAL(precision=10, scale=2), nullable=True),
        sa.Column('reason', sa.Text(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=True),
        sa.Column('waived_by', sa.BigInteger(), nullable=True),
        sa.ForeignKeyConstraint(['borrow_transaction_id'], ['borrow_transactions.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.ForeignKeyConstraint(['waived_by'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )

    # --- 7. Dependent Tables (Level 6) ---

    # payments
    op.create_table('payments',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('fine_id', sa.BigInteger(), nullable=True),
        sa.Column('amount', sa.DECIMAL(precision=10, scale=2), nullable=True),
        sa.Column('mode', sa.String(length=20), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.Column('paid_at', sa.TIMESTAMP(), nullable=True),
        sa.ForeignKeyConstraint(['fine_id'], ['fines.id'], ),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    op.drop_table('payments')
    op.drop_table('fines')
    op.drop_table('borrow_transactions')
    op.drop_table('book_copies')
    op.drop_table('racks')
    op.drop_table('reservations')
    op.drop_table('notifications')
    op.drop_table('audit_logs')
    op.drop_table('book_authors')
    op.drop_table('sections')
    op.drop_table('role_permissions')
    op.drop_table('user_roles')
    op.drop_table('books')
    op.drop_table('system_configs')
    op.drop_table('library_branches')
    op.drop_table('permissions')
    op.drop_table('roles')
    op.drop_table('users')
