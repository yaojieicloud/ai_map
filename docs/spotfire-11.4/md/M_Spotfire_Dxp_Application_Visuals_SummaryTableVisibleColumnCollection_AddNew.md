# SummaryTableVisibleColumnCollectionAddNew Method

| SummaryTableVisibleColumnCollectionAddNew Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Add an existing data column by name.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public SummaryTableVisibleColumn AddNew( string dataColumnName )
```

##### Parameters
dataColumnNameType:SystemStringThe name of the data column.
##### Return Value
Type:[SummaryTableVisibleColumn](T_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumn.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfdataColumnNamedoes not represent an existing datacolumn. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SummaryTableVisibleColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)