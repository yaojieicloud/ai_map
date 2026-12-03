# WorkItemImmutableResult Property

| WorkItemImmutableResult Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the immutable result.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Object ImmutableResult { get; }
```

##### Property Value
Type:Object
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the immutable result has not been set. |

## Remarks

---
Since the document node input of a work item may be mutate at any stage, 

            the immutable result will only be guaranteed when[IsResultValid](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsResultValid.md)returnstrueand[IsCanceled](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsCanceled.md)returns false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkItemHasImmutableResult](P_Spotfire_Dxp_Framework_Threading_WorkItem_HasImmutableResult.md)[WorkItemSetImmutableResult(Object)](M_Spotfire_Dxp_Framework_Threading_WorkItem_SetImmutableResult.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)