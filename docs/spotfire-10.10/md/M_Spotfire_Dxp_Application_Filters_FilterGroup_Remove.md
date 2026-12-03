# FilterGroupRemove Method

| FilterGroupRemove Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the[FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md)for the specified[Filter](T_Spotfire_Dxp_Application_Filters_Filter.md)from this group. If the filter is not 

            a member of this group, calling this method will not have any effect.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Remove( Filter filter )
```

##### Parameters
filterType:[Spotfire.Dxp.Application.FiltersFilter](T_Spotfire_Dxp_Application_Filters_Filter.md)The filter to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | filterisnull. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FilterGroup Class](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)