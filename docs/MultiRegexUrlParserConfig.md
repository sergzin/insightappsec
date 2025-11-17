# MultiRegexUrlParserConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parser_name** | **str** |  | [optional] 
**rule_regex** | **str** |  | [optional] 
**path_regex** | **str** |  | [optional] 
**path_parameter_groups** | **str** |  | [optional] 
**query_regex** | **str** |  | [optional] 
**query_parameter_groups** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.multi_regex_url_parser_config import MultiRegexUrlParserConfig

# TODO update the JSON string below
json = "{}"
# create an instance of MultiRegexUrlParserConfig from a JSON string
multi_regex_url_parser_config_instance = MultiRegexUrlParserConfig.from_json(json)
# print the JSON string representation of the object
print(MultiRegexUrlParserConfig.to_json())

# convert the object into a dict
multi_regex_url_parser_config_dict = multi_regex_url_parser_config_instance.to_dict()
# create an instance of MultiRegexUrlParserConfig from a dict
multi_regex_url_parser_config_from_dict = MultiRegexUrlParserConfig.from_dict(multi_regex_url_parser_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


