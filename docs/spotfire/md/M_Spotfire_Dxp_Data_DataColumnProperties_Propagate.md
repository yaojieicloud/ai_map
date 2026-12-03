# DataColumnPropertiesPropagate Method (ImportContext)

| DataColumnPropertiesPropagate Method (ImportContext) | Spotfire 15.1 API Reference |
| --- | --- |
Create a new collection of column properties where all the

            properties that are defined in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)with the[DataPropertyAttributes](T_Spotfire_Dxp_Data_DataPropertyAttributes.md)IsPropagatedare forwarded.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataColumnProperties Propagate( ImportContext importContext )
```

##### Parameters
importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.
##### Return Value
Type:[DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)A new collection of properties where the propagatable properties are

            propagated.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the import context is null. |

## Remarks

---
Properties not defined in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)are also

            propagated. This method assumes that the resulting data type is the same as the data type

            of this collection, if this is not the case then use the[Propagate(ImportContext, Boolean, IDataFormatter, DataType)](M_Spotfire_Dxp_Data_DataColumnProperties_Propagate_1.md)instead.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)Propagate Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)