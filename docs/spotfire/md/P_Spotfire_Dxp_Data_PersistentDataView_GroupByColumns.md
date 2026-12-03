# PersistentDataViewGroupByColumns Property

| PersistentDataViewGroupByColumns Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets columns which are grouped by. The list may

            be empty. The columns has to be part of the baseTable/>.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<DataColumn> GroupByColumns { get; set; }
```

##### Property Value
Type:IList[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the group by columns are not part of the table. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)