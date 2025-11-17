# EntityModelApp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the App | [optional] [readonly] 
**name** | **str** | The name of the App | 
**description** | **str** | The description of the App | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_app import EntityModelApp

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelApp from a JSON string
entity_model_app_instance = EntityModelApp.from_json(json)
# print the JSON string representation of the object
print(EntityModelApp.to_json())

# convert the object into a dict
entity_model_app_dict = entity_model_app_instance.to_dict()
# create an instance of EntityModelApp from a dict
entity_model_app_from_dict = EntityModelApp.from_dict(entity_model_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


