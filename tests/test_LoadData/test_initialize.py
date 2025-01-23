from LoadData import initialize
from unittest.mock import patch, MagicMock

from tests.conftest import valid_article

"""
Pour simuler le endpoint post, on va utiliser @patch.request.post et MagicMock
on peut aussi simuler feedToArticles et getFeed
"""

@patch("LoadData.requests.post")
@patch("ArXivExtract.feedToArticles")
@patch("ArXivExtract.getFeed")
def test_initialize_success(mock_getFeed, mock_feedToArticles, mock_post):
    """
    Teste le scénario où tout se passe bien (code 200).
    """
    #simule getFeed
    mock_getFeed.return_value = "raw_feed"

    mock_feedToArticles.return_value = [valid_article()]

    #simule requests.post
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"message": "Succès"}

    mock_post.return_value = mock_response

    #appel fonction
    initialize(1)

    #getFeed et feedToArticles
    #mock_getFeed.assert_called_once_with(1)
    mock_feedToArticles.assert_called_once_with("raw_feed")
    #post a été appelé 1 fois (car on a 1 article)
    assert mock_post.call_count == 1

    #récupère les arguments utilisés dans le post
    args, kwargs = mock_post.call_args
    assert args[0] == "http://127.0.0.1:8000/addarticle/"
    data_sent = kwargs["data"]
    #Id simplifié
    assert data_sent["Id"] == "1234.56789v1"
    # titre néttoyé
    assert "Test Title" in data_sent["title"]
    #résumé nettoyé
    assert "Résumé" in data_sent["summary"]


@patch("LoadData.requests.post")
@patch("ArXivExtract.feedToArticles")
@patch("ArXivExtract.getFeed")
def test_initialize_error(mock_getFeed, mock_feedToArticles, mock_post, capsys):
    """
    Teste le scénario où requests.post renvoie un code d'erreur != 200.
    """
    mock_getFeed.return_value = "raw_feed"

    #on simule un feed avec 2 articles
    mock_feedToArticles.return_value = [valid_article(), valid_article()]

    #simule un code 400
    mock_response = MagicMock()
    mock_response.status_code = 400
    mock_response.text = "Bad Request"

    mock_post.return_value = mock_response

    initialize(2)

    #check que getFeed appelée 2 fois
   # mock_getFeed.assert_called_once_with(2)
    #check le nombre d'appels post
    assert mock_post.call_count == 2

    #check  le message d'erreur dans la console
    captured = capsys.readouterr().out
    assert "Erreur: 400, Bad Request" in captured
