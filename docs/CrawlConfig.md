# CrawlConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**max_scan_time_in_minutes** | **int** |  | [optional] 
**max_domain** | **int** |  | [optional] 
**max_crawl_results** | **int** |  | [optional] 
**max_per_web_site_crawl_results** | **int** |  | [optional] 
**max_per_dir_crawl_results** | **int** |  | [optional] 
**max_per_link_crawl_results** | **int** |  | [optional] 
**max_per_normalized_link_crawl_result** | **int** |  | [optional] 
**max_per_dir_child_nodes** | **int** |  | [optional] 
**max_deny_list_ext_crawl_results** | **int** |  | [optional] 
**max_attack_feedback_links_count** | **int** |  | [optional] 
**max_per_file_name_crawl_results** | **int** |  | [optional] 
**max_per_query_crawl_results** | **int** |  | [optional] 
**recursion_depth** | **int** |  | [optional] 
**max_dir_depth** | **int** |  | [optional] 
**discovery_depth** | **int** |  | [optional] 
**url_repetition_tolerance** | **int** |  | [optional] 
**sequence_repetition_tolerance** | **int** |  | [optional] 
**max_reported_images** | **int** |  | [optional] 
**max_reported_links** | **int** |  | [optional] 
**max_reported_comments** | **int** |  | [optional] 
**max_reported_scripts** | **int** |  | [optional] 
**max_reported_emails** | **int** |  | [optional] 
**max_reported_forms** | **int** |  | [optional] 
**extract_crawl_browser_storage** | **bool** |  | [optional] 
**max_browser_page_wait_timeout** | **int** |  | [optional] 
**max_browser_wait_till_request_timeout** | **int** |  | [optional] 
**max_browser_dom_depth** | **int** |  | [optional] 
**max_browser_events_per_link** | **int** |  | [optional] 
**max_browser_events_per_crawl_result** | **int** |  | [optional] 
**max_browser_events_per_dom** | **int** |  | [optional] 
**max_browser_events_per_browse_dom** | **int** |  | [optional] 
**max_browser_no_new_resource_dom_count** | **int** |  | [optional] 
**not_inserted_link_count_threshold** | **int** |  | [optional] 
**max_cookies_from_javascript** | **int** |  | [optional] 
**max_cookies_same_name_from_javascript** | **int** |  | [optional] 
**max_days_threshold_good_traffic** | **int** |  | [optional] 
**crawl_prioritization** | **str** |  | [optional] 
**file_not_found_regex** | **str** |  | [optional] 
**server_error_regex** | **str** |  | [optional] 
**invalid_url_regex_attack** | **str** |  | [optional] 
**invalid_url_regex_crawl** | **str** |  | [optional] 
**nonce_regex** | **str** |  | [optional] 
**priority_links_regex** | **str** |  | [optional] 
**lock_cookies** | **bool** |  | [optional] 
**max_cookie_header_size** | **int** |  | [optional] 
**case_sensitivity** | **str** |  | [optional] 
**stay_on_port** | **bool** |  | [optional] 
**restrict_to_macro** | **bool** |  | [optional] 
**restrict_to_manual_crawling** | **bool** |  | [optional] 
**restrict_to_seed_list** | **bool** |  | [optional] 
**restrict_to_web_service** | **bool** |  | [optional] 
**restrict_to_selenium** | **bool** |  | [optional] 
**restrict_to_swagger** | **bool** |  | [optional] 
**restrict_to_agent_routes** | **bool** |  | [optional] 
**import_cookies_from_traffic** | **bool** |  | [optional] 
**page_equal_threshhold** | **float** |  | [optional] 
**page_similar_threshhold** | **float** |  | [optional] 
**experimental_crawling** | **str** |  | [optional] 
**flash** | **bool** |  | [optional] 
**enable_advanced_parsers** | **bool** |  | [optional] 
**search_for_urls** | **bool** |  | [optional] 
**cookie_comma_separator** | **bool** |  | [optional] 
**denylist_contact_forms** | **bool** |  | [optional] 
**denylist_all_forms** | **bool** |  | [optional] 
**enable_robotstxt_sitemap_crawling** | **bool** |  | [optional] 
**log_dom_contents** | **bool** |  | [optional] 
**use_browser_response_caching** | **bool** |  | [optional] 
**use_browser_response_reference_caching** | **bool** |  | [optional] 
**remove_content_security_policy** | **bool** |  | [optional] 
**page_loaded** | **str** |  | [optional] 
**page_delay_milliseconds** | **int** |  | [optional] 
**page_timeout_milliseconds** | **int** |  | [optional] 
**mock_images** | **bool** |  | [optional] 
**mock_videos** | **bool** |  | [optional] 
**screen_width** | **int** |  | [optional] 
**screen_height** | **int** |  | [optional] 
**screen_responsive** | **bool** |  | [optional] 
**inject_initial_delay_milliseconds** | **int** |  | [optional] 
**inject_combo_delay_milliseconds** | **int** |  | [optional] 
**error_limit_percentage** | **int** |  | [optional] 
**error_limit_lower_absolute** | **int** |  | [optional] 
**events_full_selectors_only** | **bool** |  | [optional] 
**events_add_iframe_events** | **bool** |  | [optional] 
**dom_element_selector_type** | **str** |  | [optional] 
**disable_before_unload** | **bool** |  | [optional] 
**seed_url_list** | [**List[SeedUrl]**](SeedUrl.md) |  | [optional] 
**scope_constraint_list** | [**List[ScopeConstraint]**](ScopeConstraint.md) |  | [optional] 
**deny_list_extension_list** | [**List[DenyListExtension]**](DenyListExtension.md) |  | [optional] 
**gray_list_extension_list** | [**List[GrayListExtension]**](GrayListExtension.md) |  | [optional] 
**binary_extension_list** | [**List[BinaryExtension]**](BinaryExtension.md) |  | [optional] 
**text_extension_list** | [**List[TextExtension]**](TextExtension.md) |  | [optional] 
**binary_content_type_list** | [**List[BinaryContentType]**](BinaryContentType.md) |  | [optional] 
**html_content_type_list** | [**List[HtmlContentType]**](HtmlContentType.md) |  | [optional] 
**text_content_type_list** | [**List[TextContentType]**](TextContentType.md) |  | [optional] 
**xml_content_type_list** | [**List[XmlContentType]**](XmlContentType.md) |  | [optional] 
**dom_restrictions_list** | [**List[DomRestrictions]**](DomRestrictions.md) |  | [optional] 
**browser_download_allowlist_list** | [**List[BrowserDownloadAllowlist]**](BrowserDownloadAllowlist.md) |  | [optional] 
**browser_do_not_download_extension_list** | [**List[BrowserDoNotDownloadExtension]**](BrowserDoNotDownloadExtension.md) |  | [optional] 
**browser_do_not_download_content_type_list** | [**List[BrowserDoNotDownloadContentType]**](BrowserDoNotDownloadContentType.md) |  | [optional] 
**locked_cookie_list** | [**List[LockedCookie]**](LockedCookie.md) |  | [optional] 
**frameworks_crawl_config** | [**FrameworksCrawlConfig**](FrameworksCrawlConfig.md) |  | [optional] 
**crawler_initialization_config** | [**CrawlerInitializationConfig**](CrawlerInitializationConfig.md) |  | [optional] 
**crawler_monitoring_config** | [**CrawlerMonitoringConfig**](CrawlerMonitoringConfig.md) |  | [optional] 

## Example

```python
from appsecapi.models.crawl_config import CrawlConfig

# TODO update the JSON string below
json = "{}"
# create an instance of CrawlConfig from a JSON string
crawl_config_instance = CrawlConfig.from_json(json)
# print the JSON string representation of the object
print(CrawlConfig.to_json())

# convert the object into a dict
crawl_config_dict = crawl_config_instance.to_dict()
# create an instance of CrawlConfig from a dict
crawl_config_from_dict = CrawlConfig.from_dict(crawl_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


