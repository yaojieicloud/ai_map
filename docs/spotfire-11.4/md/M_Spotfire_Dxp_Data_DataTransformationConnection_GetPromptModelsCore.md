# DataTransformationConnectionGetPromptModelsCore Method

| DataTransformationConnectionGetPromptModelsCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This method is used to provide the prompt models that should be used for the data source.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTransformationConnection Class](T_Spotfire_Dxp_Data_DataTransformationConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)