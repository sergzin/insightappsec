# TokenReplacementConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**global_token_replacement_list** | [**List[GlobalTokenReplacement]**](GlobalTokenReplacement.md) |  | [optional] 

## Example

```python
from appsecapi.models.token_replacement_config import TokenReplacementConfig

# TODO update the JSON string below
json = "{}"
# create an instance of TokenReplacementConfig from a JSON string
token_replacement_config_instance = TokenReplacementConfig.from_json(json)
# print the JSON string representation of the object
print(TokenReplacementConfig.to_json())

# convert the object into a dict
token_replacement_config_dict = token_replacement_config_instance.to_dict()
# create an instance of TokenReplacementConfig from a dict
token_replacement_config_from_dict = TokenReplacementConfig.from_dict(token_replacement_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


