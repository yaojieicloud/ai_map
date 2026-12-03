# DataFlowBuilderAddTransformation Method

| DataFlowBuilderAddTransformation Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)to the flow.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public int AddTransformation( DataTransformation transformation )
```

##### Parameters
transformationType:[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)The transformation to add.
##### Return Value
Type:Int32The index of the added transformation.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if thetransformationis null. |

## Remarks

---
This transformation will be executed after all the previously added transformations.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)