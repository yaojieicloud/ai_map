# FilterCollectionAddNewFilter Method (DataColumn)

| FilterCollectionAddNewFilter Method (DataColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a filter and adds it to this FilterCollection. This method will 

            make an effort to create a suitable filter for the column

            based on number of unique values and the column data type.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Filter AddNewFilter( DataColumn dataColumn )
```

##### Parameters
dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The DataColumn.
##### Return Value
Type:[Filter](T_Spotfire_Dxp_Application_Filters_Filter.md)The Filter that was created and added to this FilterCollection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | dataColumnisnull. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterCollection Class](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)AddNewFilter Overload[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)