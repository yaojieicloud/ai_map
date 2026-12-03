# FilterGroupGetFilter Method

| FilterGroupGetFilter Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds a filter in this group, given its[Name](P_Spotfire_Dxp_Application_Filters_Filter_Name.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterGroup Class](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)