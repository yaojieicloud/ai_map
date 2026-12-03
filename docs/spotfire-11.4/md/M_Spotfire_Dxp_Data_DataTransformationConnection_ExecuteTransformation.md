# DataTransformationConnectionExecuteTransformation Method

| DataTransformationConnectionExecuteTransformation Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Performs prompting for all the prompt models and after that is finished the transformation

            is executed and the resulting[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)is returned.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataRowReader ExecuteTransformation()
```

##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)A new[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)instance.
## Remarks

---
The caller is responsible to dispose the returned data reader.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTransformationConnection Class](T_Spotfire_Dxp_Data_DataTransformationConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)