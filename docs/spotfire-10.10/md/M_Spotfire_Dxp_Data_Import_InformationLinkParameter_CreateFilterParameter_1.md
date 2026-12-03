# InformationLinkParameterCreateFilterParameter Method (Guid, String, Object, ExternalDataType)

| InformationLinkParameterCreateFilterParameter Method (Guid, String, Object, ExternalDataType) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a newInformationLinkParameterrepresenting a filter parameter.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateFilterParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)