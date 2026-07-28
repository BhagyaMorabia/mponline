using LMSystem.Models;
using LMSystem.ViewModels;
using Microsoft.AspNetCore.Mvc;

namespace LMSystem.Controllers
{
    public class BorrowController : Controller
    {
        // Mocking the _context for preview purposes without an actual EF setup running locally
        public IActionResult Create(int? bookId)
        {
            // Default to 1 for preview if no bookId is provided from the UI
            if (bookId == null || bookId == 0) bookId = 1;
            
            var borrowViewModel = new BorrowViewModel
            {
                BookId = bookId.Value,
                BookTitle = "Sapiens" // Mocked title
            };
            return View(borrowViewModel);
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public IActionResult Create(BorrowViewModel model)
        {
            if (!ModelState.IsValid) return View(model);
            
            TempData["SuccessMessage"] = $"Successfully borrowed the book: {model.BookTitle}.";
            return RedirectToAction("Index", "Books");
        }

        public IActionResult Return(int? borrowRecordId)
        {
            // Default to 1 for preview if no borrowRecordId is provided from the UI
            if (borrowRecordId == null || borrowRecordId == 0) borrowRecordId = 1;
            
            var returnViewModel = new ReturnViewModel
            {
                BorrowRecordId = borrowRecordId.Value,
                BookTitle = "Sapiens",
                BorrowerName = "A. Verma",
                BorrowDate = DateTime.UtcNow.AddDays(-14)
            };
            return View(returnViewModel);
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public IActionResult Return(ReturnViewModel model)
        {
            if (!ModelState.IsValid) return View(model);
            
            TempData["SuccessMessage"] = $"Successfully returned the book: {model.BookTitle}.";
            return RedirectToAction("Index", "Books");
        }
    }
}
