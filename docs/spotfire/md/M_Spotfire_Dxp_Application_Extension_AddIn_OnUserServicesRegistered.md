# AddInOnUserServicesRegistered Method

| AddInOnUserServicesRegistered Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to lookup and access user services during the per-user startup 

            phase of the application.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void OnUserServicesRegistered( AddInServiceProvider serviceProvider )
```

##### Parameters
serviceProviderType:[Spotfire.Dxp.Application.ExtensionAddInServiceProvider](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider.md)An object that provides access to user services.
## Remarks

---
For Spotfire Web Player, the distinction between global, user and analysis services

            is important. There is one user service instance per user, and it is shared between 

            all active analyses for that user.
This method is called after all user services for a given user have been registered with the application.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)