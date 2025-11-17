# ParameterParserConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enable_base64_parameter_values** | **bool** |  | [optional] 
**multi_regex_url_parser_config_list** | [**List[MultiRegexUrlParserConfig]**](MultiRegexUrlParserConfig.md) |  | [optional] 
**standard_url_parser_config** | [**StandardUrlParserConfig**](StandardUrlParserConfig.md) |  | [optional] 

## Example

```python
from appsecapi.models.parameter_parser_config import ParameterParserConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ParameterParserConfig from a JSON string
parameter_parser_config_instance = ParameterParserConfig.from_json(json)
# print the JSON string representation of the object
print(ParameterParserConfig.to_json())

# convert the object into a dict
parameter_parser_config_dict = parameter_parser_config_instance.to_dict()
# create an instance of ParameterParserConfig from a dict
parameter_parser_config_from_dict = ParameterParserConfig.from_dict(parameter_parser_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


