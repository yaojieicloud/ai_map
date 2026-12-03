# AddInServiceProviderGetService Method (Type)

| AddInServiceProviderGetService Method (Type) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the service object of the specified type, ornullif no

            such service is available.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInServiceProvider Class](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider.md)GetService Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)