from abc import ABC
from typing import List
from pydantic import BaseModel

class IModel(ABC,BaseModel):
    pass

class S3Config(IModel):
    ak: str
    sk: str

class User(IModel):
    id: str
    name: str
    s3: S3Config

class TokenConfig(IModel):
    users: List[User]

def main():
    import yaml

    with open("resource/tokens.yml", "r") as f:
        data = yaml.safe_load(f)

    config = TokenConfig(**data)  # 여기서 검증 + 파싱

    for user in config.users:
        print(f"ID: {user.id}, Name: {user.name}")
        print(f"  S3 AK: {user.s3.ak}, SK: {user.s3.sk}")

    # for user in data["users"]:
    #     print(f"ID: {user['id']}, Name: {user['name']}")
    #     print(f"  S3 AK: {user['s3']['ak']}, SK: {user['s3']['sk']}")



    pass


if __name__ == '__main__':
    main()