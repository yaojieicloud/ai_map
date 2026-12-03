# FilterGroupGetFilter Method

| FilterGroupGetFilter Method | Spotfire 15.1 API Reference |
| --- | --- |
Finds a filter in this group, given its[Name](P_Spotfire_Dxp_Application_Filters_Filter_Name.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FilterGroup Class](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)