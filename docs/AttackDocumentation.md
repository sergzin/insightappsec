# AttackDocumentation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**references** | **Dict[str, str]** | A collection of references and links to external resources that provide more details about the attack | [optional] [readonly] 
**description** | **str** | A detailed description of the attack | [optional] [readonly] 
**recommendation** | **str** | A description of steps which may be taken in order to remediate Vulnerabilities discovered by the attack | [optional] [readonly] 

## Example

```python
from appsecapi.models.attack_documentation import AttackDocumentation

# TODO update the JSON string below
json = "{}"
# create an instance of AttackDocumentation from a JSON string
attack_documentation_instance = AttackDocumentation.from_json(json)
# print the JSON string representation of the object
print(AttackDocumentation.to_json())

# convert the object into a dict
attack_documentation_dict = attack_documentation_instance.to_dict()
# create an instance of AttackDocumentation from a dict
attack_documentation_from_dict = AttackDocumentation.from_dict(attack_documentation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


