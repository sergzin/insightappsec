# GlobalTokenReplacement


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**extraction_parameter_location** | **str** |  | [optional] 
**extraction_parameter** | **str** |  | [optional] 
**extraction_parameter_match_criteria** | **str** |  | [optional] 
**injection_parameter_location** | **str** |  | [optional] 
**injection_parameter** | **str** |  | [optional] 
**injection_parameter_match_criteria** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.global_token_replacement import GlobalTokenReplacement

# TODO update the JSON string below
json = "{}"
# create an instance of GlobalTokenReplacement from a JSON string
global_token_replacement_instance = GlobalTokenReplacement.from_json(json)
# print the JSON string representation of the object
print(GlobalTokenReplacement.to_json())

# convert the object into a dict
global_token_replacement_dict = global_token_replacement_instance.to_dict()
# create an instance of GlobalTokenReplacement from a dict
global_token_replacement_from_dict = GlobalTokenReplacement.from_dict(global_token_replacement_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


