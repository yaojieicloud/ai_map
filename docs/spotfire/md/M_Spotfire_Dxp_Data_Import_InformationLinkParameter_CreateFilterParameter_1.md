# InformationLinkParameterCreateFilterParameter Method (Guid, String, Object, ExternalDataType)

| InformationLinkParameterCreateFilterParameter Method (Guid, String, Object, ExternalDataType) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a newInformationLinkParameterrepresenting a filter parameter.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static InformationLinkParameter CreateFilterParameter( Guid elementId, string expression, Object[] values, ExternalDataType dataType )
```

##### Parameters
elementIdType:SystemGuidThe element id.expressionType:SystemStringThe expression.valuesType:SystemObjectThe values.dataTypeType:[Spotfire.Dxp.Data.InformationModelExternalDataType](T_Spotfire_Dxp_Data_InformationModel_ExternalDataType.md)Type data type, one of String, Integer, Real, Date, Time, DateTime, Clob or Blob.
##### Return Value
Type:[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)A newInformationLinkParameter.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateFilterParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)