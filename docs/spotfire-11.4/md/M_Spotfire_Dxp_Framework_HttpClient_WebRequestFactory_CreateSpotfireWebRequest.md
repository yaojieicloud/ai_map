# WebRequestFactoryCreateSpotfireWebRequest Method

| WebRequestFactoryCreateSpotfireWebRequest Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
This API is obsolete instead useCreate(Uri).Namespace:[Spotfire.Dxp.Framework.HttpClient](N_Spotfire_Dxp_Framework_HttpClient.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use WebRequest.CreateHttp or WebRequest.CreateDefault to create requests to the Spotfire server API. For authentication to the server, register an API client and use OAuth2 authentication.")] public static WebRequest CreateSpotfireWebRequest( Uri uri )
```

##### Parameters
uriType:SystemUriThe URI for which to create the request.
##### Return Value
Type:WebRequestA newWebRequestor anHttpWebRequestfor the specificuri.
## Version Information

---

##### 
Supported in: 7.11Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[WebRequestFactory Class](T_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory.md)[Spotfire.Dxp.Framework.HttpClient Namespace](N_Spotfire_Dxp_Framework_HttpClient.md)