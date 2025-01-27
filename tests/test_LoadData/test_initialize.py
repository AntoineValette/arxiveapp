from unittest.mock import MagicMock, patch

from LoadData import (
    initialize,
)  # Assurez-vous que LoadData.py est dans le chemin d'importation
from tests.conftest import valid_feed  # Importez la fonction valid_feed


@patch("LoadData.requests.post")  # Patch requests.post dans LoadData
@patch("LoadData.getFeed")  # Patch getFeed dans LoadData
def test_initialize_success(mock_getFeed, mock_post, capsys):
    """
    Teste le scénario où tout se passe bien (code 200).
    """
    # Arrange
    mock_getFeed.return_value = (
        valid_feed()
    )  # Utiliser valid_feed au lieu de "raw_feed"

    # Simule la réponse de requests.post
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"message": "Succès"}
    mock_post.return_value = mock_response

    # Act
    initialize(1)

    # Capture la sortie imprimée
    captured = capsys.readouterr()

    # Assert
    mock_getFeed.assert_called_once_with(1)
    mock_post.assert_called_once()

    # Vérifier les arguments de la requête POST
    args, kwargs = mock_post.call_args
    assert args[0] == "http://127.0.0.1:8000/addarticle/"
    data_sent = kwargs["data"]

    # Vérifier les données envoyées
    assert data_sent["Id"] == "2501.13107v1"  # Depuis valid_feed()
    assert (
        data_sent["title"]
        == "Accelerate High-Quality Diffusion Models with Inner Loop Feedback"
    )
    assert data_sent["pub_date"] == "2025-01-22 18:59:58"
    assert data_sent["update_date"] == "2025-01-22 18:59:58"
    assert (
        data_sent["authors"]
        == "['Matthew Gwilliam', 'Han Cai', 'Di Wu', 'Abhinav Shrivastava', 'Zhiyu Cheng']"
    )
    assert data_sent["categories"] == "['cs.CV']"
    assert data_sent["summary"] == "summary"

    # Vérifier la sortie imprimée
    assert captured.out == "{'message': 'Succès'}\n"


@patch("LoadData.requests.post")  # Patch requests.post dans LoadData
@patch("LoadData.getFeed")  # Patch getFeed dans LoadData
def test_initialize_post_failure(mock_getFeed, mock_post, capsys):
    """
    Teste le scénario où la requête POST échoue (code != 200).
    """
    # Arrange
    mock_getFeed.return_value = (
        valid_feed()
    )  # Utiliser valid_feed au lieu de "raw_feed"

    # Simule une réponse de requête POST échouée
    mock_response = MagicMock()
    mock_response.status_code = 400
    mock_response.text = "Bad Request"
    mock_post.return_value = mock_response

    # Act
    initialize(1)

    # Capture la sortie imprimée
    captured = capsys.readouterr()

    # Assert
    mock_getFeed.assert_called_once_with(1)
    mock_post.assert_called_once()

    # Vérifier la sortie imprimée
    assert captured.out == "Erreur: 400, Bad Request\n"
