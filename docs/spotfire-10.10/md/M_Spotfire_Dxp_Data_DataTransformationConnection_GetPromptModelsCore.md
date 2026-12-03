# DataTransformationConnectionGetPromptModelsCore Method

| DataTransformationConnectionGetPromptModelsCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This method is used to provide the prompt models that should be used for the data source.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected abstract IEnumerable<Object> GetPromptModelsCore()
```

##### Return Value
Type:IEnumerableObjectAn enumeration of the prompt models.
## Remarks

---
This method should return all the prompt models that are to be used for the data

            source. Instead of using the PromptService.Prompt method this method should be used.

            All prompt models will be prompted before the ExecuteQueryCore method is called.
A prompt model is any object which has a view registered to it. View registration can be done in the AddIn class by overriding the RegisterViews method.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTransformationConnection Class](T_Spotfire_Dxp_Data_DataTransformationConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)