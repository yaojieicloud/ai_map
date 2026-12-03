# InformationLinkDataSourceParameters Property

| InformationLinkDataSourceParameters Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a list of parameters that are applied when executing the information link.

            Parameters for elements that are not included in the information link will be ignored. If prompting is not enabled, the parameters

            will be applied unchanged. If prompting is enabled, a parameter is used

            as default value in a prompt step if the target element is the same. Parameters for elements not included in any prompt steps are

            applied unchanged (also in the prompt steps).

            The parameters are persisted with the data source when saving an analysis, and are re-applied when opening the same analysis.   

            See[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)for a description on how to create a parameter.

            This argument is optional and may be set to
```csharp
null
```
.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IList<InformationLinkParameter> Parameters { get; set; }
```

##### Property Value
Type:IList[InformationLinkParameter](T_Spotfire_Dxp_Data_Import_InformationLinkParameter.md)The parameters.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[InformationLinkDataSource Class](T_Spotfire_Dxp_Data_Import_InformationLinkDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)