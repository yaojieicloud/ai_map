# ConnectivityServiceServerPublicUri Property

| ConnectivityServiceServerPublicUri Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the public Uri of the Spotfire Server currently connected to.

            This will be the Uri configured as "Public Address" in the Spotfire server configuration.

            This Uri should always be used when displaying links to the server, to library files or to the Web Player.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Uri ServerPublicUri { get; }
```

##### Property Value
Type:Uri
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the client is not online. |

## Remarks

---
The Uri might not be the same as the Uri used in the client because in a clustered environment a client can connect directly to the server

            instead of using the load balancer address.
Always check if the client is online, using IsOnline, before using this function.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[ConnectivityService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)