# DataFlowDataSource Property

| DataFlowDataSource Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a copy of theDataSourcethat this flow is based on.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFlow Class](T_Spotfire_Dxp_Data_DataFlow.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)