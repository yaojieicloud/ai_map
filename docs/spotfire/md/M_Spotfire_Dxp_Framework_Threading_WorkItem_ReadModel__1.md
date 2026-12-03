# WorkItemReadModelTModel Method

| WorkItemReadModelTModel Method | Spotfire 15.1 API Reference |
| --- | --- |
Allows reading the associated worker model in a thread-safe way.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)