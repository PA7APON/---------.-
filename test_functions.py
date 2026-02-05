from functions import add, divide, get_user_full_name
def test_add():
    assert add(2, 3) == 5
    assert add(2, 2) == 4
    assert add(10, -5) == 5
def test_get_user_full_name():
    user = {
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com"
    }
    assert get_user_full_name(user) == "John Doe"
def test_user_has_email():
    user = {
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com"
    }
    assert "email" in user
import pytest
@pytest.fixture
def sample_user_data():
    @pytest.fixture
    def sample_user_data():
        def test_get_user_full_name_with_fixture(sample_user_data):
            assert get_user_full_name(sample_user_data) == "Jane Doe"
            def test_user_has_email_with_fixture(sample_user_data):
             assert "email" in sample_user_data
test_cases = [
(1, 2, 3), 
(-1, -1, -2), 
(5, 0, 5), 
(-1, 1, 0), 
(3.5, 2.5, 6.0) 
]
@pytest.mark.parametrize("a, b, expected", test_cases)
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected
    from functions import divide
def test_divide_by_zero_raises_error():
    with pytest.raises(ValueError):
        divide(10, 0)
        @pytest.mark.math
        def test_add():
            def test_add_parametrized(a, b, expected):
                def test_get_user_full_name_with_fixture(sample_user_data):
                    def test_user_has_email_with_fixture(sample_user_data):
                        import pytest
from functions import add, get_user_full_name
@pytest.mark.math
def test_add():
    def test_add():
        assert add(2, 3) == 5
        assert add(2, 2) == 4
        assert add (10, -5) == 5
@pytest.mark.math
def test_add_parametrized(a, b, expected):
    def smaple_user_data():
        return {
        "First_name": "Jane",
        "Last_name": "Doe",
        "email": "jane.doe@example.com"    
        }
@pytest.mark.user_profile
def test_get_user_full_name_with_fixture(sample_user_data):
    def test_get_user_full_name():
        user = {
        "First_name": "Jhon",
        "Last_name": "Doe",
        "email": "jhon.doe@example.com"
        }
        assert get_user_full_name(user) == "Jhon Doe"
@pytest.mark.user_profile            
def test_user_has_email_with_fixture(sample_user_data):
    def test_user_has_email():
        user = {
        "First_name": "Jhon",
        "Last_name": "Doe",
        "email": "jhon.doe@example.com"
        }
        assert "email" in user
@pytest.fixture
def test_get_user_full_name_with_fixture(sample_user_data):
    assert get_user_full_name(sample_user_data) == "Jane Doe"
    def test_user_has_email_with_fixture(sample_user_data):
        assert "email" in sample_user_data
test_cases = [
(1, 2, 3),
(-1, -1, -2),
(5, 0, 5),
(-1, 1, 0),
(3.5, 2.5, 6.0)
]
@pytest.mark.parametrize("a, b, expected", test_cases)
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected
from functions import divide
def test_divide_by_zero_raises_error():
    with pytest.raises(ValueError):
        divide(10, 0)
#Задача №1
from functions import is_valid_password
def test_valid_password_10_chars():
    assert is_valid_password("password12") == True

def test_short_password_5_chars():
    assert is_valid_password("short") == False

def test_boundary_password_8_chars():
    assert is_valid_password("12345678") == True

@pytest.mark.parametrize("password,expected", [
    ("password12", True),    
    ("short", False),         
    ("12345678", True),      
])
def test_all_cases(password, expected):
    assert is_valid_password(password) == expected

#Задача №2    
from functions import get_age_group
@pytest.mark.parametrize("age,expected_group", [
    (0, "ребенок"),
    (12, "ребенок"),
    (13, "подросток"),
    (14, "подросток"),
    (17, "подросток"),
    (18, "взрослый"),
])
def test_get_age_group(age, expected_group):
    result = get_age_group(age)
    assert result == expected_group, f"Возраст {age}: ожидалось '{expected_group}', получено '{result}'"