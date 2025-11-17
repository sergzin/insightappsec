# EntityModelTag


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Tag | [optional] [readonly] 
**name** | **str** | The name of the Tag | 
**creator** | [**ReadOnlyIdResource**](ReadOnlyIdResource.md) |  | [optional] 
**create_time** | **str** | The time the Tag was created | [optional] [readonly] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_tag import EntityModelTag

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelTag from a JSON string
entity_model_tag_instance = EntityModelTag.from_json(json)
# print the JSON string representation of the object
print(EntityModelTag.to_json())

# convert the object into a dict
entity_model_tag_dict = entity_model_tag_instance.to_dict()
# create an instance of EntityModelTag from a dict
entity_model_tag_from_dict = EntityModelTag.from_dict(entity_model_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


