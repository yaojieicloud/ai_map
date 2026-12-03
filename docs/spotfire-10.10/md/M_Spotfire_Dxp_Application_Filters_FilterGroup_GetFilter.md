# FilterGroupGetFilter Method

| FilterGroupGetFilter Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds a filter in this group, given its[Name](P_Spotfire_Dxp_Application_Filters_Filter_Name.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public FilterHandle GetFilter( string name )
```

##### Parameters
nameType:SystemStringThe name of the filter to get.
##### Return Value
Type:[FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md)The filter with specified name, 

            ornullif no such filter exists.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | nameisnull. |
| ArgumentException | nameis an empty string. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FilterGroup Class](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)