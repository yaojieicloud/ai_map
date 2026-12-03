# ColumnsOutputResultColumns Property

| ColumnsOutputResultColumns Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the columns created by this output.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnsOutput Class](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)