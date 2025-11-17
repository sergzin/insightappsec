# TokenReplacement


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**extraction_token_location** | **str** |  | [optional] 
**extraction_token_regex** | **str** |  | [optional] 
**injection_token_location** | **str** |  | [optional] 
**injection_token_regex** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.token_replacement import TokenReplacement

# TODO update the JSON string below
json = "{}"
# create an instance of TokenReplacement from a JSON string
token_replacement_instance = TokenReplacement.from_json(json)
# print the JSON string representation of the object
print(TokenReplacement.to_json())

# convert the object into a dict
token_replacement_dict = token_replacement_instance.to_dict()
# create an instance of TokenReplacement from a dict
token_replacement_from_dict = TokenReplacement.from_dict(token_replacement_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


