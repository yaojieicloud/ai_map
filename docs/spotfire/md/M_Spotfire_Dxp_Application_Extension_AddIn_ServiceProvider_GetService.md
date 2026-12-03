# AddInServiceProviderGetService Method (Type)

| AddInServiceProviderGetService Method (Type) | Spotfire 15.1 API Reference |
| --- | --- |
Gets the service object of the specified type, ornullif no

            such service is available.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Object GetService( Type serviceType )
```

##### Parameters
serviceTypeType:SystemTypeA type object that specifies the type of service object to get.
##### Return Value
Type:ObjectThe service instance, which is an object of type serviceType.-or-null if there is no service object of type serviceType available.
##### Implements
IServiceProviderGetService(Type)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInServiceProvider Class](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider.md)GetService Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)