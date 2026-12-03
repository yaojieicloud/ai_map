# PersistentDataViewGroupByColumns Property

| PersistentDataViewGroupByColumns Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets columns which are grouped by. The list may

            be empty. The columns has to be part of the baseTable/>.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)