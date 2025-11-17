# HttpParameter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**value** | **str** |  | [optional] 
**match_criteria** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.http_parameter import HttpParameter

# TODO update the JSON string below
json = "{}"
# create an instance of HttpParameter from a JSON string
http_parameter_instance = HttpParameter.from_json(json)
# print the JSON string representation of the object
print(HttpParameter.to_json())

# convert the object into a dict
http_parameter_dict = http_parameter_instance.to_dict()
# create an instance of HttpParameter from a dict
http_parameter_from_dict = HttpParameter.from_dict(http_parameter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


