# DataFlowDataSource Property

| DataFlowDataSource Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a copy of theDataSourcethat this flow is based on.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFlow Class](T_Spotfire_Dxp_Data_DataFlow.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)