# InformationLinkParameterCreateFilterParameter Method (Guid, String, Object, ExternalDataType)

| InformationLinkParameterCreateFilterParameter Method (Guid, String, Object, ExternalDataType) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a newInformationLinkParameterrepresenting a filter parameter.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[InformationLinkParameter Class](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)CreateFilterParameter Overload[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)