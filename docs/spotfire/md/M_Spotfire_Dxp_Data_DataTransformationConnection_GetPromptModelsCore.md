# DataTransformationConnectionGetPromptModelsCore Method

| DataTransformationConnectionGetPromptModelsCore Method | Spotfire 15.1 API Reference |
| --- | --- |
This method is used to provide the prompt models that should be used for the data source.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTransformationConnection Class](T_Spotfire_Dxp_Data_DataTransformationConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)