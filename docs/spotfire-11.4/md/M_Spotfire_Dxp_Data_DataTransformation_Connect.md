# DataTransformationConnect Method

| DataTransformationConnect Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Connects to theinputreader.

            A[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)can then be retrieved from the[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataTransformationConnection Connect( ImportContext importContext, DataRowReader input )
```

##### Parameters
importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.inputType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The input reader.
##### Return Value
Type:[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md)The connected transformation.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTransformation Class](T_Spotfire_Dxp_Data_DataTransformation.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)