# WebRequestFactoryCreateSpotfireWebRequest Method

| WebRequestFactoryCreateSpotfireWebRequest Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
This API is obsolete instead useCreate(Uri).Namespace:[Spotfire.Dxp.Framework.HttpClient](N_Spotfire_Dxp_Framework_HttpClient.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[WebRequestFactory Class](T_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory.md)[Spotfire.Dxp.Framework.HttpClient Namespace](N_Spotfire_Dxp_Framework_HttpClient.md)