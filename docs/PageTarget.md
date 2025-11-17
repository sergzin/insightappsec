# PageTarget


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelTarget]**](EntityModelTarget.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_target import PageTarget

# TODO update the JSON string below
json = "{}"
# create an instance of PageTarget from a JSON string
page_target_instance = PageTarget.from_json(json)
# print the JSON string representation of the object
print(PageTarget.to_json())

# convert the object into a dict
page_target_dict = page_target_instance.to_dict()
# create an instance of PageTarget from a dict
page_target_from_dict = PageTarget.from_dict(page_target_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


