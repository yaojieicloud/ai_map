# DataFlowDataSource Property

| DataFlowDataSource Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a copy of theDataSourcethat this flow is based on.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataSource DataSource { get; }
```

##### Property Value
Type:[DataSource](T_Spotfire_Dxp_Data_DataSource.md)
## Remarks

---
TheDataSourceis used as input to the first[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).

            If no transformations are added then theDataSourceis the output of the flow.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFlow Class](T_Spotfire_Dxp_Data_DataFlow.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)