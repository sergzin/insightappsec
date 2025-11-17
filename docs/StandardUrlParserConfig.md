# StandardUrlParserConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path_name_value_delimiters** | **str** |  | [optional] 
**path_parameter_delimiters** | **str** |  | [optional] 
**query_name_value_delimiters** | **str** |  | [optional] 
**query_parameter_delimiters** | **str** |  | [optional] 
**path_params_value_regex** | **str** |  | [optional] 
**start_path_params_position** | **int** |  | [optional] 

## Example

```python
from appsecapi.models.standard_url_parser_config import StandardUrlParserConfig

# TODO update the JSON string below
json = "{}"
# create an instance of StandardUrlParserConfig from a JSON string
standard_url_parser_config_instance = StandardUrlParserConfig.from_json(json)
# print the JSON string representation of the object
print(StandardUrlParserConfig.to_json())

# convert the object into a dict
standard_url_parser_config_dict = standard_url_parser_config_instance.to_dict()
# create an instance of StandardUrlParserConfig from a dict
standard_url_parser_config_from_dict = StandardUrlParserConfig.from_dict(standard_url_parser_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


