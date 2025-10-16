from src.infra.db.tests.users_repository import UsersRepositorySpy
from .user_finder import UserFinder


def test_find():
    first_name = 'oi'

    repo = UsersRepositorySpy()
    user_finder = UserFinder(repo)

    response = user_finder.find(first_name)
    
    assert repo.select_user_attributes["first_name"] == first_name
    assert response["type"] == "Users"
    assert response["count"] == len(response["attributes"])
    assert response["attributes"] != []


def test_find_error_in_valid_name():
    first_name = 'oi214'

    repo = UsersRepositorySpy()
    user_finder = UserFinder(repo)

    try:
        user_finder.find(first_name)
        assert False
    except Exception as exception:
        assert str(exception) == "Nome inválido para busca"


def test_find_error_in_long_name():
    first_name = 'oiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii'

    repo = UsersRepositorySpy()
    user_finder = UserFinder(repo)

    try:
        user_finder.find(first_name)
        assert False
    except Exception as exception:
        assert str(exception) == "Nome muito grande para busca"


def test_find_error_user_not_found():
    # Aqui criamos uma nova classe só para o teste de erro, pois no repositório spy, ele vem
    # preenchido com alguns usuários, não queremos isso, queremos vazio para que dê erro de  
    # usuário não encontrado
    class UsersRepositoryError(UsersRepositorySpy):
        def select_user(self, first_name: str):
            return []
        
    first_name = 'oi'

    repo = UsersRepositoryError()
    user_finder = UserFinder(repo)

    try:
        user_finder.find(first_name)
        assert False
    except Exception as exception:
        assert str(exception) == "Usuário não encontrado"
