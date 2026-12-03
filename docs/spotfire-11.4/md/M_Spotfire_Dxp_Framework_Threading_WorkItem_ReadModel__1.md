# WorkItemReadModelTModel Method

| WorkItemReadModelTModel Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Allows reading the associated worker model in a thread-safe way.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool ReadModel<TModel>( Action<TModel> readAction ) where TModel : DocumentNode
```

##### Parameters
readActionType:SystemActionTModelThe read action delegate.
##### Type Parameters
TModelThe type of the worker model.
##### Return Value
Type:Booleantrueif the read values were still valid in the live document when the read transaction ended.
## Remarks

---
The document node argument passed to the read action can benull.

            The returned value is equivalent to the value returned by[IsResultValid](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsResultValid.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)