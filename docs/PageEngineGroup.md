# PageEngineGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelEngineGroup]**](EntityModelEngineGroup.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_engine_group import PageEngineGroup

# TODO update the JSON string below
json = "{}"
# create an instance of PageEngineGroup from a JSON string
page_engine_group_instance = PageEngineGroup.from_json(json)
# print the JSON string representation of the object
print(PageEngineGroup.to_json())

# convert the object into a dict
page_engine_group_dict = page_engine_group_instance.to_dict()
# create an instance of PageEngineGroup from a dict
page_engine_group_from_dict = PageEngineGroup.from_dict(page_engine_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


