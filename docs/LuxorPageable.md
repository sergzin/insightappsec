# LuxorPageable


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page_token** | **str** |  | [optional] 
**offset** | **int** |  | [optional] 
**sort** | [**Sort**](Sort.md) |  | [optional] 
**page_size** | **int** |  | [optional] 
**page_number** | **int** |  | [optional] 
**paged** | **bool** |  | [optional] 
**unpaged** | **bool** |  | [optional] 

## Example

```python
from appsecapi.models.luxor_pageable import LuxorPageable

# TODO update the JSON string below
json = "{}"
# create an instance of LuxorPageable from a JSON string
luxor_pageable_instance = LuxorPageable.from_json(json)
# print the JSON string representation of the object
print(LuxorPageable.to_json())

# convert the object into a dict
luxor_pageable_dict = luxor_pageable_instance.to_dict()
# create an instance of LuxorPageable from a dict
luxor_pageable_from_dict = LuxorPageable.from_dict(luxor_pageable_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


