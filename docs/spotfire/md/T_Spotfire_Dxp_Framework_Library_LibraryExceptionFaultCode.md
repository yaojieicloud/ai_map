# LibraryExceptionFaultCode Enumeration

| LibraryExceptionFaultCode Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Fault codes for LibraryExceptions.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum LibraryExceptionFaultCode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Undefined | 0 | Undefined fault. |
|   | EntryTitleInvalid | 1 | Library entry title is invalid. |
|   | EntryExist | 2 | Library entry exists. |
|   | EntryDoesNotExist | 3 | Library entry does not exist. |
|   | InvalidParent | 4 | The parent entry is invalid, for example wrong type etc. |
|   | EntryWrongType | 5 | Library entry is of wrong type. |
|   | UserDirectoryException | 6 | Any error from using the User Directory. |
|   | ClientIsOffline | 7 | The client is offline. |
|   | UserUnauthorized | 8 | User is unauthorized to perform the requested operation. |
|   | UnexpectedResult | 9 | The result from the server was unexpected or incomplete. |
|   | AttachmentFailure | 10 | Failed to upload or download attachment. |
|   | LibraryServiceException | 11 | Any failures from a LibraryServiceException. |
|   | LibraryServiceNotRunning | 12 | Obsolete.When the library service is not running. |
|   | LibraryAccessControlServiceException | 13 | Specifies any failures from a LibraryAccessControlServiceException. |
|   | InsufficientPermissions | 14 | The user has insufficient permissions to an item. |
|   | InvalidSearchExpression | 15 | The user has entered an invalid search expression. |
|   | QueryTimeout | 16 | The query timed out. |
|   | DatabaseFull | 17 | The database is full. |
|   | IllegalArgument | 18 | An illegal argument was provided. |
|   | MaximumFolderDepthExceeded | 19 | The maximum folder depth has been exceeded. |
|   | UnknownType | 20 | An unknown library type was provided. |
|   | JobDoesNotExist | 21 | The job does not exist. |
|   | JobCanceled | 22 | The job was canceled. |
|   | JobNotFinished | 23 | The job has not finished. |
|   | Other | 30 | Any other errors. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)