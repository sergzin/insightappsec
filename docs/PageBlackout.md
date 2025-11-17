# PageBlackout


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelBlackout]**](EntityModelBlackout.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_blackout import PageBlackout

# TODO update the JSON string below
json = "{}"
# create an instance of PageBlackout from a JSON string
page_blackout_instance = PageBlackout.from_json(json)
# print the JSON string representation of the object
print(PageBlackout.to_json())

# convert the object into a dict
page_blackout_dict = page_blackout_instance.to_dict()
# create an instance of PageBlackout from a dict
page_blackout_from_dict = PageBlackout.from_dict(page_blackout_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


