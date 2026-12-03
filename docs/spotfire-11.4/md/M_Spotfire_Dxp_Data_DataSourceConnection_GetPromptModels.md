# DataSourceConnectionGetPromptModels Method

| DataSourceConnectionGetPromptModels Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get an enumeration of the prompt models that should be used for prompting.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IEnumerable<Object> GetPromptModels()
```

##### Return Value
Type:IEnumerableObjectThe prompt models.
## Remarks

---
This method should only be used if the connection was created using the 

            ConnectWithDelayedPrompting call.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataSourceConnection Class](T_Spotfire_Dxp_Data_DataSourceConnection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)