from sqlalchemy import inspect


def validate_schema(engine, metadata, expected_tables):
    inspector = inspect(engine)
    expected_tables = set(expected_tables)

    existing_tables = set(inspector.get_table_names())

    missing_tables = expected_tables - existing_tables
    unexpected_tables = existing_tables & expected_tables

    if missing_tables:
        raise RuntimeError(
            f"Missing tables: {sorted(missing_tables)}"
        )

    for table_name in expected_tables:
        orm_table = metadata.tables[table_name]

        db_columns = {
            column["name"]: column
            for column in inspector.get_columns(table_name)
        }

        orm_columns = {
            column.name: column
            for column in orm_table.columns
        }

        if set(db_columns) != set(orm_columns):
            raise RuntimeError(
                f"Column mismatch in '{table_name}'. "
                f"Database: {sorted(db_columns)}; "
                f"ORM: {sorted(orm_columns)}"
            )

        for column_name, orm_column in orm_columns.items():
            db_column = db_columns[column_name]

            if not orm_column.type._compare_type_affinity(
                db_column["type"]
            ):
                raise RuntimeError(
                    f"Type mismatch: {table_name}.{column_name}. "
                    f"Database: {db_column['type']}; "
                    f"ORM: {orm_column.type}"
                )

            if orm_column.nullable != db_column["nullable"]:
                raise RuntimeError(
                    f"Nullability mismatch: "
                    f"{table_name}.{column_name}"
                )

    print("Database schema validation successful.")