# PageAttackTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelAttackTemplate]**](EntityModelAttackTemplate.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_attack_template import PageAttackTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of PageAttackTemplate from a JSON string
page_attack_template_instance = PageAttackTemplate.from_json(json)
# print the JSON string representation of the object
print(PageAttackTemplate.to_json())

# convert the object into a dict
page_attack_template_dict = page_attack_template_instance.to_dict()
# create an instance of PageAttackTemplate from a dict
page_attack_template_from_dict = PageAttackTemplate.from_dict(page_attack_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


