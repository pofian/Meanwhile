import os


class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://meanwhile:meanwhile_dev@localhost:5432/meanwhile",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
