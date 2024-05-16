
class Here:

    def __init__(self, here_url, here_api_key, here_app_id, here_app_code):

        self.here_url = here_url
        self.here_api_key = here_api_key
        self.here_app_id = here_app_id
        self.here_app_code = here_app_code

    def _location(self, **kwargs):

        import requests

        params = {}

        if 'postalcode' in kwargs:
            params.update({"qq": 'postalCode=' + kwargs['postalcode']})
            params.update({"in": 'countryCode:' + kwargs["country"]})
        else:
            params.update({"q": kwargs['searchtext']})

        params.update({"apiKey": self.here_api_key})

        location = requests.get(
            self.here_url,
            params
        )

        results = location.json()['items']

        return(results)

    def location(self, search_string):
        from . import utils

        results = []

        country = utils.postal_code(search_string)

        if country:
            results = self._location(
                postalcode=search_string,
                country=country
            )
        else:
            results = self._location(
                searchtext=search_string
            )

        if len(results) == 0:
            raise Exception(f"No results found for {search_string}")
        elif len(results) > 1:
            # If all GPS positions match, return last entry
            positions = [x['position'] for x in results]
            if all(i == positions[0] for i in positions):
                return results[-1]

            # matches = ' '.join([x["Location"]["Address"]["Label"] for x in results])
            matches = ' '.join([x["address"]["label"] for x in results])
            raise Exception(f"Multiple results found for {search_string}: {matches}")

        return(results[0])
