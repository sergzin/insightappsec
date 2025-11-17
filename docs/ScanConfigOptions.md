# ScanConfigOptions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**detailed_logging** | **bool** |  | [optional] 
**display_imminent_license_expiry_message** | **bool** |  | [optional] 
**java_script_engine** | **str** |  | [optional] 
**scan_module_parameter_files_list** | [**List[ScanModuleParameterFiles]**](ScanModuleParameterFiles.md) |  | [optional] 
**crawl_config** | [**CrawlConfig**](CrawlConfig.md) |  | [optional] 
**attacker_config** | [**AttackerConfig**](AttackerConfig.md) |  | [optional] 
**auth_config** | [**AuthConfig**](AuthConfig.md) |  | [optional] 
**proxy_config** | [**ProxyConfig**](ProxyConfig.md) |  | [optional] 
**ssl_cert_config** | [**SslCertConfig**](SslCertConfig.md) |  | [optional] 
**network_settings_config** | [**NetworkSettingsConfig**](NetworkSettingsConfig.md) |  | [optional] 
**performance_config** | [**PerformanceConfig**](PerformanceConfig.md) |  | [optional] 
**http_headers_config** | [**HttpHeadersConfig**](HttpHeadersConfig.md) |  | [optional] 
**manual_crawling_config** | [**ManualCrawlingConfig**](ManualCrawlingConfig.md) |  | [optional] 
**parameter_training_config** | [**ParameterTrainingConfig**](ParameterTrainingConfig.md) |  | [optional] 
**auto_sequence_config** | [**AutoSequenceConfig**](AutoSequenceConfig.md) |  | [optional] 
**macro_config** | [**MacroConfig**](MacroConfig.md) |  | [optional] 
**selenium_config** | [**SeleniumConfig**](SeleniumConfig.md) |  | [optional] 
**web_service_config** | [**WebServiceConfig**](WebServiceConfig.md) |  | [optional] 
**one_time_token_config** | [**OneTimeTokenConfig**](OneTimeTokenConfig.md) |  | [optional] 
**parameter_parser_config** | [**ParameterParserConfig**](ParameterParserConfig.md) |  | [optional] 
**parameter_value_config** | [**ParameterValueConfig**](ParameterValueConfig.md) |  | [optional] 
**chrome_host_config** | [**ChromeHostConfig**](ChromeHostConfig.md) |  | [optional] 
**token_replacement_config** | [**TokenReplacementConfig**](TokenReplacementConfig.md) |  | [optional] 
**chatbot_config** | [**ChatbotConfig**](ChatbotConfig.md) |  | [optional] 

## Example

```python
from appsecapi.models.scan_config_options import ScanConfigOptions

# TODO update the JSON string below
json = "{}"
# create an instance of ScanConfigOptions from a JSON string
scan_config_options_instance = ScanConfigOptions.from_json(json)
# print the JSON string representation of the object
print(ScanConfigOptions.to_json())

# convert the object into a dict
scan_config_options_dict = scan_config_options_instance.to_dict()
# create an instance of ScanConfigOptions from a dict
scan_config_options_from_dict = ScanConfigOptions.from_dict(scan_config_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


