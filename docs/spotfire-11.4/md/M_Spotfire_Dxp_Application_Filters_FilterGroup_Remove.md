# FilterGroupRemove Method

| FilterGroupRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the[FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md)for the specified[Filter](T_Spotfire_Dxp_Application_Filters_Filter.md)from this group. If the filter is not 

            a member of this group, calling this method will not have any effect.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterGroup Class](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)