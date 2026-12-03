# ColumnsOutputResultColumns Property

| ColumnsOutputResultColumns Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the columns created by this output.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<DataColumn> ResultColumns { get; }
```

##### Property Value
Type:IList[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)
## Remarks

---
May be empty if the[DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)has not been executed yet

            or if those columns have been removed.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnsOutput Class](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)